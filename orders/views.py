from rest_framework import generics, filters
from rest_framework.permissions import IsAuthenticated
from .models import Order, Role
from .serializers import OrderSerializer
from .permissions import IsManager, IsOrderOwnerOrManager
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

class OrderListCreateView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['order_date', 'total_price']
    ordering_fields = ['order_date', 'total_price']

    @extend_schema(
        parameters=[
            OpenApiParameter(
                name='order_date',
                type=OpenApiTypes.DATETIME,
                location=OpenApiParameter.QUERY,
                description='Filter orders by order date (format: YYYY-MM-DDTHH:MM:SSZ)',
                required=False,

            ),
            OpenApiParameter(
                name='total_price',
                type=OpenApiTypes.DECIMAL,
                location=OpenApiParameter.QUERY,
                description='Filter orders by total price (exact match)',
                required=False,

            ),
            OpenApiParameter(
                name='ordering',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Which field to use when ordering the results (e.g., total_price, -total_price, order_date, -order_date)',
                required=False,

            ),
        ],
        responses={200: OrderSerializer(many=True)},
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def get_queryset(self):
        if Role.objects.filter(user=self.request.user, role='manager').exists():
            return Order.objects.all()
        return Order.objects.filter(customer=self.request.user)

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

class OrderDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, IsOrderOwnerOrManager]
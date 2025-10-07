from django.urls import path

from api.views import users, contractors, services, assemblers, reports

urlpatterns = [

    # Authentication
    path('register/', users.CreateUserView.as_view()),
    path('login/', users.create_access_token),
    path('refresh-token/', users.refresh_access_token),

    # Administração de Montadores
    path('admin/assemblers/', users.ListUsers.as_view()),
    path('admin/assemblers/update-status/<int:pk>/', users.update_user_status),

    # Administração de contratantes
    path('admin/contractors/', contractors.ContractorListCreateView.as_view()),
    path('admin/contractors/<int:pk>/', contractors.ContractorDetailView.as_view()),
    path('admin/contractors/<int:parent>/subcontractors/', contractors.SubContractorListCreateView.as_view()),
    path('admin/contractors/<int:parent>/subcontractors/<int:pk>', contractors.SubContractorDetailView.as_view()),

    # Administração de Serviços
    path('admin/services/<int:contractor_id>/', services.ServiceListCreate.as_view()),
    path('admin/services/<int:contractor_id>/<int:pk>/', services.ServiceDetailView.as_view()),
    path('admin/services/designate/<int:service_id>/', services.service_designate),

    # Visualização de montadores
    path('assemblers/services/', assemblers.AssemblerListServiceView.as_view()),
    path('assemblers/services/<int:pk>/', assemblers.AssemblerServiceDetailView.as_view()),
    path('assemblers/services/<int:pk>/finished/', assemblers.assembler_service_finished),

    # todo: Falta implementar sistema de aceitação por montador
    # path('assemblers/services/<int:pk>/accept/', assemblers.assembler_service_accept),

    path('reports/balance/', reports.AllBalanceListView.as_view()),
    path('reports/balance/<int:pk>/',reports.BalanceDetailView.as_view()),

    # Visualização de usuários
    path('user/profile/', users.UserDetailView.as_view()),
]

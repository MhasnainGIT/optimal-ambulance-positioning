from django.urls import path, re_path
from django.contrib import admin
from Remote_User import views as remoteuser
from optimal_ambulance_positioning import settings
from Service_Provider import views as serviceprovider
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # ✅ Home/login route (cleaned)
    path('', remoteuser.login, name="login"),

    # ✅ Remote_User views
    path('Register1/', remoteuser.Register1, name="Register1"),
    path('Predict_Ambulance_Positioning_Type/', remoteuser.Predict_Ambulance_Positioning_Type, name="Predict_Ambulance_Positioning_Type"),
    path('ViewYourProfile/', remoteuser.ViewYourProfile, name="ViewYourProfile"),

    # ✅ Service_Provider views
    path('serviceproviderlogin/', serviceprovider.serviceproviderlogin, name="serviceproviderlogin"),
    path('View_Remote_Users/', serviceprovider.View_Remote_Users, name="View_Remote_Users"),

    # ✅ Regex-based chart views
    re_path(r'^charts/(?P<chart_type>\w+)$', serviceprovider.charts, name="charts"),
    re_path(r'^charts1/(?P<chart_type>\w+)$', serviceprovider.charts1, name="charts1"),
    re_path(r'^likeschart/(?P<like_chart>\w+)$', serviceprovider.likeschart, name="likeschart"),
    re_path(r'^likeschart1/(?P<like_chart1>\w+)$', serviceprovider.likeschart1, name="likeschart1"),

    # ✅ Other views
    path('View_Predicted_Ambulance_Positioning_Type_Ratio/', serviceprovider.View_Predicted_Ambulance_Positioning_Type_Ratio, name="View_Predicted_Ambulance_Positioning_Type_Ratio"),
    path('Train_Test_DataSets/', serviceprovider.Train_Test_DataSets, name="Train_Test_DataSets"),
    path('View_Predicted_Ambulance_Positioning_Type/', serviceprovider.View_Predicted_Ambulance_Positioning_Type, name="View_Predicted_Ambulance_Positioning_Type"),
    path('Download_Trained_DataSets/', serviceprovider.Download_Trained_DataSets, name="Download_Trained_DataSets"),
]

# ✅ Static media files handling
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

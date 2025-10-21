from django.db import models

class ClientRegister_Model(models.Model):
    username = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    password = models.CharField(max_length=255)  # ✅ Must be at least 128 or 255
    phoneno = models.CharField(max_length=10)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)


    def __str__(self):
        return self.username


class ambulance_positioning_prediction(models.Model):
    Fid = models.TextField()
    Temp = models.TextField()
    Wind = models.TextField()
    Date_Time = models.TextField()
    Age_band_of_driver = models.TextField()
    Sex_of_driver = models.TextField()
    Vehicle_driver_relation = models.TextField()
    Driving_experience = models.TextField()
    Type_of_vehicle = models.TextField()
    Area_accident_occured = models.TextField()
    Types_of_Junction = models.TextField()
    Type_of_collision = models.TextField()
    Number_of_vehicles_involved = models.TextField()
    Number_of_casualties = models.TextField()
    Vehicle_movement = models.TextField()
    Cause_of_accident = models.TextField()
    Accident_severity = models.TextField()
    Ambulace_Allocated = models.TextField()
    Ambulace_Pickedup = models.TextField()
    Latitude = models.TextField()
    Longitude = models.TextField()
    Prediction = models.TextField()

    def __str__(self):
        return f"{self.Fid} - {self.Prediction}"


class detection_ratio(models.Model):
    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)

    def __str__(self):
        return self.names


class detection_accuracy(models.Model):
    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)

    def __str__(self):
        return self.names

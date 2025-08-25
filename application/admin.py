from django.contrib import admin
from .models import student_model

class student_admin(admin.ModelAdmin):
    list_display=['id','S_School','S_Name','S_Age','S_Place','S_Marks','S_Image']
    list_display_links=['S_School']
    list_filter=['id']
    list_editable=['S_Name']
admin.site.register(student_model,student_admin)



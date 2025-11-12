from django.contrib import admin
from .models import chaiVariety,chaiReview,chaiCertificate,store


# Register your models here.
class chaiReviewInline(admin.TabularInline):
    model=chaiReview
    extra=2

class chaivarietyAdmin(admin.ModelAdmin):
    list_display=('name','type','date_added')
    inlines=[chaiReviewInline]

class storeAdmin(admin.ModelAdmin):
    list_display=('name','location')
    #filter_horizontal=('chai_varieties',)

class chaicertificateAdmin(admin.ModelAdmin):
    list_display=('chai','certificate_number')        

admin.site.register(chaiVariety,chaivarietyAdmin)
admin.site.register(store,storeAdmin)
admin.site.register(chaiCertificate,chaicertificateAdmin)

# admin.site.register(chaiVariety)
# admin.site.register(store)
# admin.site.register(chaiCertificate)



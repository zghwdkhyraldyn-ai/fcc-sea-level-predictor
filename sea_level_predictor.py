import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. استيراد البيانات
    df = pd.read_csv('epa-sea-level.csv')

    # 2. إنشاء مخطط التشتت (Scatter Plot)
    plt.figure(figsize=(12, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', label='Original Data', s=10)

    # 3. إنشاء خط التوقعات الأول (من عام 1880 إلى 2050)
    # استخدام جميع البيانات الموجودة
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # إنشاء سنوات ممتدة حتى 2050
    years_extended = pd.Series([i for i in range(1880, 2051)])
    # حساب قيم y بناءً على معادلة الانحدار الخطي: y = mx + c
    line_all = res_all.slope * years_extended + res_all.intercept
    
    plt.plot(years_extended, line_all, 'r', label='Fits all data (1880-2050)')

    # 4. إنشاء خط التوقعات الثاني (من عام 2000 إلى 2050)
    # تصفية البيانات لتبدأ من عام 2000 وما بعده فقط
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    
    years_recent = pd.Series([i for i in range(2000, 2051)])
    line_recent = res_recent.slope * years_recent + res_recent.intercept
    
    plt.plot(years_recent, line_recent, 'green', label='Fits recent data (2000-2050)')

    # 5. إضافة العناوين والتسميات
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # 6. حفظ الصورة وإرجاع الشكل
    plt.savefig('sea_level_plot.png')
    return plt.gca()

import streamlit as st
import pandas as pd
from datetime import date
import os
import time
import random



if 'slider_value' not in st.session_state:

    st.session_state.a = 0
    st.session_state.t1 = random.randint(20, 30)
    st.session_state.t2 = random.randint(18, 35)
    st.session_state.t3 = random.randint(45, 65)
    st.session_state.t4 = random.randint(-120, 80)
    st.session_state.t5 = 4
    st.session_state.t6 = random.randint(-30, 30)
    st.session_state.c = random.randint(0, 60)
    st.session_state.c1 = random.randint(0, 24)
    st.session_state.weap = random.randint(1, 100)
    st.session_state.d = round(random.uniform(0, 10), 1)
    st.session_state.slider_value = True
if st.session_state.weap < 25:
    color1 = "blue"
    text3 = "Враждебную сигатуру не возможно игнорировать \nВыбрана модицикация: \n'Компактный испульсный эмиттер'"
elif st.session_state.weap < 50:
    color1 = "brown"
    text3 = "Враждебная сигнатура не является целью \nВыбрана модицикация: \n'Повышенная маневрированность'"
elif st.session_state.weap < 75:
    color1 = "red"
    text3 = "Враждебную сигатуру не возможно игнорировать. Уязвима к термическим повреждениям \nВыбрана модицикация: \n'Выброс тепла'"
else:
    color1 = "green"
    text3 = "Враждебная сигнатура представляет критическую опасность \nВыбрана модицикация: \n'Маскировка'"
if st.session_state.a > 75:
    text1 = "Критические повреждения корпуса"
elif st.session_state.a > 50:
    text1 = "Сильное повреждение корпуса"
elif st.session_state.a > 25:
    text1 = "Корпус поврежден"
else:
    text1 = "Незначительные повреждения"
if 'hit' not in st.session_state:
    st.session_state.hit = 0
if 'select' not in st.session_state:
    st.session_state.select = random.choice(['Чужой','Свой'])

st.title("ИНТЕРФЕЙС ДРОНА 'АР'\nМодуль: R-66Y")
st.header("Введите ключ доступа")

pass1 = "AkdjRUwNwqjUQ"
pass2 = st.text_input("Введите ваш ключ доступа к дрону", type='password', value="AkdjRUwNwqjUQ")

if pass2 == pass1:
    cal1, cal2 = st.columns(2, gap="small")
    with cal1:
        if st.button("+1", type="secondary", use_container_width=False):
            st.session_state.a = min(100, st.session_state.a + 1)
        if st.button("+10", type="secondary", use_container_width=False):
            st.session_state.a = min(100, st.session_state.a + 10)
    with cal2:
        if st.button("-1", type="secondary", use_container_width=False):
            st.session_state.a = max(0, st.session_state.a - 1)
        if st.button("-10", type="secondary", use_container_width=False):
            st.session_state.a = max(0, st.session_state.a - 10)
    st.progress(st.session_state.a / 100, text=f"Повреждения корпуса: {st.session_state.a}%")
    st.markdown(f"<h6>{text1}</h6>", 
    unsafe_allow_html=True)
    col1, col2 = st.columns([2, 1])
    with col2:
        st.subheader("Сканирование местности")
        select1 = st.selectbox("Определение местности", options=['Безопасная', 'Нейтральная', 'Опасная'])
        select2 = st.selectbox("Выбор местности", options=['Жилой отсек', 'Мастерская', 'Отсек силовой установки', 'Внешний корпус', 'КХБиоО', 'Неизвестно'])
        if select2 == "Жилой отсек":
            
            temper = st.session_state.t1
        elif select2 == "Мастерская":
            temper = st.session_state.t2
        elif select2 == "Отсек силовой установки":
            temper = st.session_state.t3
        elif select2 == "Внешний корпус":
            temper = st.session_state.t4
        elif select2 == "КХБиоО":
            temper = st.session_state.t5
        else:
            temper = st.session_state.t6
        st.markdown(f"Температура окружающей среды: {temper}°C")
        if 3 < temper < 50:
            fk = 21 + (0.42 * (temper - 21))

        else:
            fk = 21 + (0.72 * (temper - 21))
            st.error(f"Активируется протокол теплообмена")
        st.markdown(f"Температура внутри корпуса: {round(fk, 1)}°C")
        if fk < -25 or fk > 75:
            st.error("КРИТИЧЕСКАЯ ТЕМПЕРАТУРА. ДАЛЬНЕЙШАЯ РАБОТОСПОСОБНОСТЬ НЕВОЗМОЖНА")

    
    with col1:
        st.subheader("Основные функции модуля 'Скарабей'")
        
        with st.expander("Корпус"):
            st.markdown(f"""Сплав из сверхмощных материалов

**Диапазон рабочих температур**: от -42,9 до +96 °C 

**Интегрированный мультитул (правый предплечье)**: Выдвижные отвертки, гекс-ключи, манипулятор-захват с точностью до микрона, микросварщик.

**Дозиметр и анализатор спектров (левый предплечье)**: Для обнаружения радиации, ядов, анализа состава атмосферы и материалов.

**Тактический фонарь/ослепляющая вспышка (пальцы левой кисти)**: Регулируемая мощность.

**Порты для проводного подключения (запястья, задняя часть «шеи»)**: Стандартные и защищенные интерфейсы для взлома, скачивания данных, прямого управления техникой.

**Модуль базового медицинского сканирования (ладонь правой кисти)**: Может диагностировать основные травмы у гуманоидов.

**Физические усилители**: Сила захвата – до 500 кг. Скорость реакции – в 3.2 раза выше человеческой нормы. Встроенная система балансировки.

**Защита**: Легкая титановая броня на жизненно важных узлах. Электромагнитная экранировка (базовая).""")
        
        with st.expander("Возможности"):
            st.markdown("""Тактический анализ: Может оценивать угрозы, строить вероятностные модели боя, выделять на дисплее пилота уязвимые точки противника.

**Пилотирование**: Может взять на себя управление кораблем для выполнения сложных маневров или при вашей недееспособности (требует вашего голосового разрешения или экстренного протокола).

**Ремонт**: Автономный ремонт корабельных систем, включая выход в открытый космос (при наличии магнитных креплений).

**Взлом**: Программные утилиты для преодоления цифровых замков и защиты слабого и среднего уровня.

**Протокол «Тень»**: Режим снижения шумов (акустических, тепловых, электромагнитных) для скрытного перемещения. Сильно расходует энергию.

**Протокол «Бастион»**: Кратковременное перенаправление энергии с нежизненно важных систем на усиление щитов корабля или создание локального энергетического барьера. После использования требует длительной перезарядки.

**Ограничения**: Отсутствует креативное мышление. Действует в рамках протоколов и ваших приказов. Воспринимает мир через данные и вероятности. Физически уязвим для мощного импульсного оружия и электромагнитных импульсов (ЭМИ). Не может проводить сложный ремонт самого себя без внешней помощи и специфических деталей.""")
        
        with st.expander("Условия использования и гарантия"):
            st.text("""Гарантийные обязательства станции на оборудование аннулируются при:

1. Использовании вне заявленных рабочих температур (например, в активной зоне реактора без дополнительного теплового экрана).

2. Механических повреждениях, полученных при нарушении правил эксплуатации (например, попытке преодолеть препятствие высотой более 100 мм).

3. Самостоятельной модификации конструкции или программного обеспечения дрона.

4. Воздействии на электронные компоненты аномального радиационного фона или электромагнитных импульсов, не предусмотренных базовой спецификацией.""")
        
            if st.button("Галочка"):
                st.info("Вы дали согласие на ознакомление с условием пользование")
            else:
                st.error("В случае вашего согласия, нажмите на кнопку")
    
    st.subheader("Боевой режим")
    coll1, coll2 = st.columns(2)
    with coll1:
        if select1 == "Нейтральная" or select1 == "Опасная":
            with st.spinner("Поиск сигнатур"):
                time.sleep(1)
                if st.session_state.select == "Свой":
                    st.info("Индетифицирована союзная единица. Игнорирование")
                else:
                    st.error("Обнаружен враг")
                    with st.spinner("Производится выбор вооружения"):
                        time.sleep(1)
                        st.markdown(f"<h6 style='color:{color1};'>{text3}</h6>", 
                        unsafe_allow_html=True)
                    if st.session_state.weap < 25 or 50 < st.session_state.weap < 75:
                        color2 = 'gray'
                        text4 = 'Готов к выстрелу. Жду команды'
                        st.info(f"Подсчет попаданий по цели \n{st.session_state.hit}/3")
                        if st.session_state.hit < 3:
                            if st.button("Произвести выстрел"):

                                st.session_state.open = random.randint(1,3)
                                if st.session_state.open == 3:
                                    st.session_state.hit += 1
                                    st.session_state.a = max(0, st.session_state.a - 10)
                                    st.rerun()
                                else:
                                    aarraaa = random.randint(1, 5)
                                    st.session_state.a = max(0, st.session_state.a + aarraaa)
                                    st.session_state.a = min(100, st.session_state.a)
                                    st.rerun()
                            st.markdown(f"<h6 style='color:{color2};'>{text4}</h6>", unsafe_allow_html=True)
                        else:
                            st.info("Цель уничтожена")
        else:
            st.markdown("Ожидание...")
else:
    st.error("КОД НЕ ВЕРНЫЙ")

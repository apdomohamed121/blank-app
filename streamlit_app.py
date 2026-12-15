import streamlit as st

st.set_page_config(
    page_title="حساب مقاسات الأثاث",
    page_icon="🪚",
    layout="centered"
)

st.title("🪚 برنامج حساب مقاسات الأثاث")

st.subheader("🏠 نوع الوحدة")

unit_type = st.selectbox(
    "اختر نوع الوحدة",
    [
        "علب مطبخ علوية",
        "علب مطبخ سفلية",
        "دريسنج روم"
    ]
)

if unit_type == "علب مطبخ علوية":

    st.header("🪵 حساب علب المطبخ العلوية")

    st.subheader("إعدادات الخشب")

    wood = st.number_input(
        "سمك الخشب (سم)",
        min_value=0.1,
        value=1.8,
        step=0.1,
        format="%.1f"
    )

    door_clearance = st.number_input(
        "خلوص الضلف (سم)",
        min_value=0.0,
        value=0.4,
        step=0.1,
        format="%.1f"
    )

    st.subheader("📏 مقاسات الوحدة")

    width = st.number_input(
        "عرض الوحدة (سم)", min_value=0.1, value=80.0
    )

    height = st.number_input(
        "ارتفاع الوحدة (سم)", min_value=0.1, value=75.0
    )

    depth = st.number_input(
        "عمق الوحدة (سم)", min_value=0.1, value=58.0
    )

    st.subheader("🪵 مكان تركيب القاعدة والقرصة")

    base_position = st.radio(
        "القاعدة",
        ["من جوه", "من بره"],
        horizontal=True
    )

    top_position = st.radio(
        "القرصة",
        ["من جوه", "من بره"],
        horizontal=True
    )

    st.subheader("🔢 عدد القطع")

    shelves_count = st.number_input(
        "عدد الأرفف",
        min_value=0,
        value=5,
        step=1
    )

    doors_count = st.number_input(
        "عدد الضلف",
        min_value=1,
        value=2,
        step=1
    )

    st.subheader("🚪 اختيار المقبض")

    handle = st.radio(
        "الضلفة",
        ["بمقبض", "بدون مقبض"],
        horizontal=True
    )

    if st.button(
        "احسب المقاسات",
        type="primary",
        use_container_width=True
    ):

        # حساب القاعدة
        if base_position == "من جوه":
            base = width - (wood * 2)
        else:
            base = width - 0.2

        # حساب القرصة
        if top_position == "من جوه":
            top = width - (wood * 2)
        else:
            top = width - wood

        # حساب الأرفف
        shelf_width = width - (wood * 2)
        shelf_depth = depth - 3

        # حساب الظهر
        back_width = width - wood
        back_height = height - 2

        # حساب الضلف
        door_width = (width - door_clearance) / doors_count

        if handle == "بمقبض":
            door_height = height + 2
        else:
            door_height = height - 0.2

        st.success("تم حساب المقاسات")

        st.subheader("📋 نتائج حساب التقطيع")

        st.write(f"نوع الوحدة: {unit_type}")
        st.write(f"سمك الخشب: {wood:.1f} سم")
        st.write(f"خلوص الضلف: {door_clearance:.2f} سم")

        st.write("### القاعدة والقرصة")
        st.write(f"القاعدة ({base_position}): {base:.2f} سم")
        st.write(f"القرصة ({top_position}): {top:.2f} سم")

        st.write("### الأرفف")
        st.write(f"عدد الأرفف: {shelves_count}")
        st.write(
            f"مقاس الرف الواحد: {shelf_width:.2f} × {shelf_depth:.2f} سم"
        )

        st.write("### الظهر")
        st.write(
            f"مقاس الظهر: {round(back_width)} × {back_height:.2f} سم"
        )

        st.write("### الضلف")
        st.write(f"عدد الضلف: {doors_count}")

        if doors_count == 1:
            st.write(f"عرض الضلفة: {door_width:.2f} سم")
        else:
            st.write(f"عرض الضلفة الواحدة: {door_width:.2f} سم")

        st.write(f"طول الضلفة: {door_height:.2f} سم")
        st.write(f"اختيار المقبض: {handle}")

else:
    st.info(f"قسم {unit_type} قيد التجهيز.")

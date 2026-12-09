import streamlit as st

#st.write("This is lesson 14 content.")

#count = 0 
#if st.button('click me'):
 #   st.write("Button clicked")
  #  count +=1

#st.write(f"Button clicked {count} times.")

#st.session_state.count = count


if 'count' not in st.session_state:
    st.session_state.count = 0

if st.button('click me'):
    st.session_state.count += 1

st.write(st.session_state.count)
st.button('reset', on_click=lambda: st.session_state.update({'count': 0}))
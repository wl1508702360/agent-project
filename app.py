"""
streamlit
"""
import time

import streamlit as st
from agent.react_agent import ReactAgent


st.title("智能扫地机器人系统")
st.divider()

if "message" not in st.session_state:
    st.session_state["message"] = []

if "agent" not in st.session_state:
    st.session_state["agent"] = ReactAgent()

for msg in st.session_state["message"]:
    st.chat_message(msg["role"]).write(msg["content"])

# for msg in st.session_state["message"]:
# 用户输入提示词
prompt = st.chat_input()
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role": "user", "content": prompt})

    # message_placeholder = st.empty()
    # full_res = ""
    response_message = []
    stream_res = st.session_state["agent"].execute_stream(prompt)
    def capture(generator, cache_list):
        for chunk in generator:
            cache_list.append(chunk)
            for char in chunk:
                time.sleep(0.01)
                yield char
    st.chat_message("assistant").write_stream(capture(stream_res,response_message))
    st.session_state["message"].append({"role": "assistant", "content":  "".join(response_message)})
    st.rerun()

    # 未起到效果 - 这种方式还是需要看的
    # with st.chat_message("assistant"):
    #     message_placeholder = st.empty()
    #     full_res = ""
    #
    #     stream_res = st.session_state["agent"].execute_stream(prompt)
    #
    #     for chunk in stream_res:
    #         full_res += chunk
    #         message_placeholder.markdown(full_res+"▌")
    #
    #     # 显示完整响应
    #     message_placeholder.markdown(full_res)
    #
    #     st.session_state["message"].append({"role": "assistant", "content": full_res})


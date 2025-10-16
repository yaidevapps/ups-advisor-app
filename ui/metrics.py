# ui/metrics.py

import streamlit as st

def display_progress_metrics(total_progress, comm_progress, biz_progress):
    """
    Displays the main progress metrics using data from the logic engine.
    """
    with st.container(gap="medium", border=False):
        st.subheader("Graduation Progress")
        
        with st.container(gap='medium', border=False):
            with st.container(gap=None, border=False):
                # --- Total Progress Toward Graduation ---
                total_completed = total_progress['completed']
                total_required = total_progress['required']
                progress_percent = min(total_completed / total_required, 1.0)
                st.progress(progress_percent, text=f"{total_completed:.2f} / {total_required} Units Completed")

            with st.container(horizontal=False, gap='small', border=False):
                col_metrics_01, col_metrrics_02, _, _ = st.columns(4, gap='small')
                with col_metrics_01:
                    with st.container(gap=None, border=True, height='stretch', horizontal_alignment='center'):
                        # --- Communications Major Progress ---
                        comm_completed = comm_progress['units_completed']
                        comm_required = comm_progress['units_required']
                        st.metric(
                            label="Major Progress (Communications)", 
                            value=f"{comm_completed:.2f} / {comm_required}", 
                            delta="Units",
                            width='content',
                            border=False
                        )

                with col_metrrics_02:
                    with st.container(gap=None, border=True, height='stretch', horizontal_alignment='center'):
                        # --- Business Minor Progress ---
                        biz_completed = biz_progress['units_completed']
                        biz_required = biz_progress['units_required']
                        st.metric(
                            label="Minor Progress (Business)", 
                            value=f"{biz_completed:.2f} / {biz_required}", 
                            delta="Units",
                            width='content',
                            border=False
                        )
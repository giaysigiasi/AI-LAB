FROM rocm/pytorch:latest

# Install Jupyter
RUN pip install jupyter

# Set the command or keep as is
CMD ["jupyter", "notebook", "--ip=0.0.0.0", "--allow-root", "--no-browser"]
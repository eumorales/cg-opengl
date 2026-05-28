import glfw
from OpenGL.GL import *
import OpenGL.GL.shaders
import numpy as np
import sys

janela = None
largura = 800
altura = 600

shader_tri = None
shader_quad = None

vao_main = None
vao_t1 = None
vao_t2 = None
vao_q = None
vao_tri = None

vs_src = """#version 400
layout(location = 0) in vec3 pos;
layout(location = 1) in vec3 col;
out vec3 vcol;
void main() {
    vcol = col;
    gl_Position = vec4(pos, 1.0);
}
"""

fs_src = """#version 400
in vec3 vcol;
out vec4 outColor;
void main() {
    outColor = vec4(vcol, 1.0);
}
"""

def resize(win, w, h):
    global largura, altura
    largura = w
    altura = h

def init_gl():
    global janela
    if not glfw.init():
        sys.exit()
    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 4)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 0)
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
    janela = glfw.create_window(largura, altura, "OpenGL", None, None)
    if not janela:
        glfw.terminate()
        sys.exit()
    glfw.make_context_current(janela)
    glfw.set_window_size_callback(janela, resize)

def make_shader(src, t):
    s = glCreateShader(t)
    glShaderSource(s, src)
    glCompileShader(s)
    if not glGetShaderiv(s, GL_COMPILE_STATUS):
        raise Exception(glGetShaderInfoLog(s))
    return s

def build_shader():
    global shader_tri, shader_quad
    v = make_shader(vs_src, GL_VERTEX_SHADER)
    f = make_shader(fs_src, GL_FRAGMENT_SHADER)

    shader_tri = glCreateProgram()
    glAttachShader(shader_tri, v)
    glAttachShader(shader_tri, f)
    glLinkProgram(shader_tri)

    shader_quad = glCreateProgram()
    glAttachShader(shader_quad, v)
    glAttachShader(shader_quad, f)
    glLinkProgram(shader_quad)

def create_main():
    global vao_main
    pts = [
        -0.7,0.8,0,-0.5,0.4,0,-0.9,0.4,0,
         0.7,0.4,0,0.9,0.8,0,0.5,0.8,0
    ]
    col = [
        1,1,0,0,1,1,1,0,1,
        1,0,0,0,1,0,0,0,1
    ]
    vao_main = glGenVertexArrays(1)
    glBindVertexArray(vao_main)

    b1 = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, b1)
    glBufferData(GL_ARRAY_BUFFER, np.array(pts, dtype=np.float32), GL_STATIC_DRAW)
    glEnableVertexAttribArray(0)
    glVertexAttribPointer(0,3,GL_FLOAT,False,0,None)

    b2 = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, b2)
    glBufferData(GL_ARRAY_BUFFER, np.array(col, dtype=np.float32), GL_STATIC_DRAW)
    glEnableVertexAttribArray(1)
    glVertexAttribPointer(1,3,GL_FLOAT,False,0,None)

def create_ex4():
    global vao_t1, vao_t2

    p1 = [-0.7,0.1,0,-0.5,-0.3,0,-0.9,-0.3,0]
    c1 = [1,0.5,0]*3
    vao_t1 = glGenVertexArrays(1)
    glBindVertexArray(vao_t1)

    b = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, b)
    glBufferData(GL_ARRAY_BUFFER, np.array(p1, dtype=np.float32), GL_STATIC_DRAW)
    glEnableVertexAttribArray(0)
    glVertexAttribPointer(0,3,GL_FLOAT,False,0,None)

    b = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, b)
    glBufferData(GL_ARRAY_BUFFER, np.array(c1, dtype=np.float32), GL_STATIC_DRAW)
    glEnableVertexAttribArray(1)
    glVertexAttribPointer(1,3,GL_FLOAT,False,0,None)

    p2 = [0.7,0.1,0,0.9,-0.3,0,0.5,-0.3,0]
    c2 = [0.5,0,0.5]*3
    vao_t2 = glGenVertexArrays(1)
    glBindVertexArray(vao_t2)

    b = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, b)
    glBufferData(GL_ARRAY_BUFFER, np.array(p2, dtype=np.float32), GL_STATIC_DRAW)
    glEnableVertexAttribArray(0)
    glVertexAttribPointer(0,3,GL_FLOAT,False,0,None)

    b = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, b)
    glBufferData(GL_ARRAY_BUFFER, np.array(c2, dtype=np.float32), GL_STATIC_DRAW)
    glEnableVertexAttribArray(1)
    glVertexAttribPointer(1,3,GL_FLOAT,False,0,None)

def create_square():
    global vao_q
    pts = [
        -0.8,-0.5,0,-0.4,-0.5,0,-0.8,-0.9,0,
        -0.8,-0.9,0,-0.4,-0.5,0,-0.4,-0.9,0
    ]
    col = [0,0.8,0.8]*6
    vao_q = glGenVertexArrays(1)
    glBindVertexArray(vao_q)

    b = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, b)
    glBufferData(GL_ARRAY_BUFFER, np.array(pts, dtype=np.float32), GL_STATIC_DRAW)
    glEnableVertexAttribArray(0)
    glVertexAttribPointer(0,3,GL_FLOAT,False,0,None)

    b = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, b)
    glBufferData(GL_ARRAY_BUFFER, np.array(col, dtype=np.float32), GL_STATIC_DRAW)
    glEnableVertexAttribArray(1)
    glVertexAttribPointer(1,3,GL_FLOAT,False,0,None)

def create_tri():
    global vao_tri
    pts = [0.6,-0.5,0,0.8,-0.9,0,0.4,-0.9,0]
    col = [0.9,0.6,0.1]*3
    vao_tri = glGenVertexArrays(1)
    glBindVertexArray(vao_tri)

    b = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, b)
    glBufferData(GL_ARRAY_BUFFER, np.array(pts, dtype=np.float32), GL_STATIC_DRAW)
    glEnableVertexAttribArray(0)
    glVertexAttribPointer(0,3,GL_FLOAT,False,0,None)

    b = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, b)
    glBufferData(GL_ARRAY_BUFFER, np.array(col, dtype=np.float32), GL_STATIC_DRAW)
    glEnableVertexAttribArray(1)
    glVertexAttribPointer(1,3,GL_FLOAT,False,0,None)

def loop():
    while not glfw.window_should_close(janela):
        glClearColor(0.2,0.3,0.3,1)
        glClear(GL_COLOR_BUFFER_BIT)
        glViewport(0,0,largura,altura)

        glUseProgram(shader_tri)
        glBindVertexArray(vao_main)
        glDrawArrays(GL_TRIANGLES,0,6)

        glBindVertexArray(vao_t1)
        glDrawArrays(GL_TRIANGLES,0,3)

        glBindVertexArray(vao_t2)
        glDrawArrays(GL_TRIANGLES,0,3)

        glUseProgram(shader_quad)
        glBindVertexArray(vao_q)
        glDrawArrays(GL_TRIANGLES,0,6)

        glUseProgram(shader_tri)
        glBindVertexArray(vao_tri)
        glDrawArrays(GL_TRIANGLES,0,3)

        glfw.swap_buffers(janela)
        glfw.poll_events()

        if glfw.get_key(janela, glfw.KEY_ESCAPE) == glfw.PRESS:
            glfw.set_window_should_close(janela, True)

    glfw.terminate()

def run():
    init_gl()
    create_main()
    create_ex4()
    create_square()
    create_tri()
    build_shader()
    loop()

if __name__ == "__main__":
    run()

import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties as font
import matplotlib.animation as animation
import random

def implicit_figure_mpl():
    # 隱性建立 figure
    x = [1,2,3,4,5]     # 建立要畫的資料
    plt.plot(x)         # 執行時，會判斷 figure 物件是否存在
                        # 自動建立一個 figure 物件，並且在裡頭建立一個 axes 座標系統
    return plt.show() 

def explicit_figure_mpl():
    # 顯性建立 figure，使用 .figure() 方法建立畫布
    x = [1,2,3,4,5]     # 建立要畫的資料
    y = [5,4,3,2,1]
    fig1 = plt.figure(facecolor="pink", figsize=(8,3), num=1)    # 顯性建立一張 figure，回傳 figure 物件並存在變數 fig
    fig2 = plt.figure(num=1)        # 加入 num=1 的參數設定，就可以讓圖表繪製在同一個畫布上
    """
    .figure 參數
    num: 畫布的唯一標記，如果不指定 num，每次執行 figure() 方法時會產生新的畫布
    figsize: 畫布長寬尺寸，單位為英吋
    dpi: 畫布分辨率，表示一英吋裡有幾個像素
    facecolor: 背景色，色號或顏色英文名稱都行
    edgecolor: 外框顏色，色號或顏色英文名稱都行
    linewidth: 外框粗細
    frameon: 是否顯示外框和背景色，設定 False 表示不顯示
    """
    plt.subplot()       # 建立一個子圖（axes），但沒有指定行列數，預設為 1 個子圖
    plt.plot(x)
    plt.plot(y)
    return plt.show()

def subplot_mpl():
    """
    參數
    nrows(垂直)
    ncols(水平)
    index(位置)
    同一張畫布裡 subplot() 方法的 row 和 column 設定必須相同
    如果不設定參數，預設畫出一張子圖表
    """
    x = [1,2,3,4,5]
    y = [5,4,3,2,1]
    fig = plt.figure()
    plt.subplot(221)        # 也可寫2,2,1
    plt.plot(x)
    plt.subplot(224)        # 第一個數字 2：整個 figure 要切成 2 列（rows）
                            # 第二個數字 2：整個 figure 要切成 2 欄（columns）
                            # 第三個數字 4：這張子圖放在第四個位置
    plt.plot(y)
    plt.show()

def subplots_mpl():
    # 建立多個子圖表
    # 透過設定 nrows 和 ncols 參數建立子圖表的二維陣列，就能在指定的位置繪製子圖表
    # 如果不設定參數，預設畫出一張子圖表
    x = [1,2,3,4,5]
    y = [5,4,3,2,1]
    fig, ax = plt.subplots(2,2,constrained_layout=True)
    ax[0,0].plot(x)
    ax[1,1].plot(y)
    plt.show()

def add_subplot_mpl():
    # 用 add_subplot() 將子圖表添加到畫布裡指定的位置
    # 添加時需要設定 nrows、ncols 和 index 參數
    x = [1,2,3,4,5]
    y = [5,4,3,2,1]
    fig = plt.figure()
    fig.add_subplot(221)
    plt.plot(x)
    fig.add_subplot(224)
    plt.plot(y)
    plt.show()

def tight_layout_mpl():
    # 用 tight_layout() 子圖表會自動保持合適的間距
    x = [1,2,3,4,5,6]
    y = [5,4,3,2,1]
    fig, ax = plt.subplots(2,2)
    ax[0,0].plot(x)
    ax[1,1].plot(y)
    plt.tight_layout()
    plt.show()

def adjust_mpl():
    x = [1,2,3,4,5,6,7,8,9,10]
    y = [5,4,3,2,1]
    fig, ax = plt.subplots(2,2)
    ax[0,0].plot(x)
    ax[1,1].plot(y)
    """
    使用 subplots_adjust() 可以根據使用者的設定，調整子圖表的間距
    參數
    比例參數: left, right, bottom, top
    空間參數: wspace, hspace
    """
    plt.subplots_adjust(hspace=1, wspace=0.5, left=0.2)
    plt.show()

def tool_mpl():
    # 使用 subplot_tool() 會開啟一個可調整的視窗
    # 可從上方看到子圖表的間距設定(比例參數和空間參數)
    # 可拖曳搖桿改變參數值找到理想狀態，再用 adjust 去調整
    x = [1,2,3,4,5,6,7,8,9,10]
    y = [5,4,3,2,1]
    fig, ax = plt.subplots(2,2)
    ax[0,0].plot(x)
    ax[1,1].plot(x)
    plt.subplot_tool()
    plt.show()

def subplot2grid_mpl():
    x = [1,2,3,4,5]
    y = [5,4,3,2,1]
    fig = plt.figure()
    """
    使用 subplot2grid() 可以建立「跨欄」或「跨列」的圖表
    shape: 圖表的大小，以 (int, int) 表示
    loc: 圖表的起始位置，以 (int, int) 表示
    rowspan: 圖表的跨列數值，預設 1
    colspan: 圖表的跨欄數值，預設 1
    """
    plt.subplot2grid((3,3), (0, 1), rowspan=2, colspan=2)   # (3,3),(0, 1) 等同 332
    plt.plot(x)
    plt.subplot(331)
    plt.plot(x)
    plt.subplot(339)
    plt.plot(y)
    plt.show()

def title_mpl():
    x = [1,2,3,4,5]
    fig = plt.figure()
    plt.plot(x)
    plt.title('title')     # 設定 title
    plt.show()

def set_title_mpl():
    # 如果是使用 subplots() ，則改用 set_title() 設定標題
    x = [1,2,3,4,5]
    fig, ax = plt.subplots()
    ax.set_title('set title')    # 設定 title
    """
    設定圖表的標題文字
    參數
    fontdict: 文字設定字典檔，可設定 fontsize 大小、fontweight 粗細、color 顏色等
              fontdict 範例用法 {'fontsize':20,'color':'red'}
    loc: 擺放位置，預設 center，可設定 left 和 right，同一個圖表可以同時出現左、右、中三個位置的標籤
    y: 垂直位置，預設 1 為最上方，0 在下方
    pad: 距離圖表的位置，預設 6
    """     
    ax.plot(x)
    plt.show()

def suptitle_mpl():
    # 主標題用 suptitle() 設定
    x = [1,2,3,4,5]
    y = [5,4,3,2,1]
    fig, ax = plt.subplots(1,2)
    plt.suptitle('test')    # 設定圖表 主title
    ax[0].set_title('xxx')  # 設定子圖表 title
    ax[1].set_title('yyy')  # 設定子圖表 title
    ax[0].plot(x)
    ax[1].plot(y)
    plt.show()

def xy_label_mpl():
    x = [1,2,3,4,5]
    fig = plt.figure()
    plt.plot(x)
    """
    xlabel()、ylabel() 可以設定 xy 軸的標籤
    參數
    fontdict: 文字設定字典檔，可設定 fontsize 大小、fontweight 粗細、color 顏色等
    loc: 擺放位置，xlabel() 預設 center，可設定 left 和 right，ylabel() 預設 center，
         可設定 top 和 bottom
    pad: 距離圖表的位置，預設 6
    rotation: 逆時針旋轉角度
    """
    plt.xlabel('x-axis',{'fontsize':20,'color':'red'}, rotation=30)      # 設定 x 軸標籤
    plt.ylabel('y-axis',{'fontsize':20,'color':'green'})    # 設定 y 軸標籤
    plt.show()

def xy_lim_mpl():
    x = [1,2,3,4,5]
    fig = plt.figure()
    plt.plot(x)
    # 設定 xy 軸邊界值，沒有設定預設採用資料的最大值和最小值
    plt.xlim(0,10)      # 設定 x 軸邊界為 0～10
    plt.ylim(0,10)      # 設定 y 軸邊界為 0～10
    plt.show()

def xy_ticks_mpl():
    x = [1,2,3,4,5]
    fig = plt.figure()
    plt.plot(x)
    # 設定 xy 軸的刻度，參數有 ticks 和 labels 兩種，使用串列作為資料型態，支援文字屬性
    # 設定 x 軸刻度為 0,2,4,6,8 對應的 a,b,c,d,e
    plt.xticks([0,2,4,6,8],['a','b','c','d','e'],fontsize=20)  
    # 設定 y 軸刻度為 2,4,6,8,10
    plt.yticks([2,4,6,8,10],fontsize=20) 
    plt.show()

def tick_params_mpl():
    # 設定刻度的顯示樣式
    x = [1,2,3,4,5]
    fig = plt.figure()
    plt.plot(x)
    plt.tick_params(
        axis='x',           # 針對哪個軸做設定，預設 both，可以設定 x 或 y
        color='red',        # 刻度的顏色
        width=5,            # 刻度的寬度
        length=10,          # 刻度的長度
        direction='in',     # 刻度位置，預設 out，可以設定 in 或 inout
        colors='red')       # 刻度的顏色
    plt.show()

def grid_mpl():
    x = [1,2,3,4,5]
    fig = plt.figure()
    plt.plot(x)
    # 設定圖表的網格
    plt.grid(
        visible=True,       # 是否顯示網格，預設 False 不顯示，True 則顯示
        axis='y',           # 顯示哪個軸，預設 both，可以設定 x 或 y
        color='pink',       # 隔線顏色
        which='major',      # 顯示哪種隔線，預設 both，可以設定 major 或 minor
        dashes=(3,3),       # 虛線，內容使用 (長度,間隔)
        linewidth=5,        # 隔線粗細，預設 1
        linestyle=':',      # 隔線樣式，使用 -、--、-.、: 等線條格式
        alpha=0.5)            # 隔線透明度，預設 1 完全不透明，設定 0 完全透明
    plt.show()

def legend_mpl():
    x = [1,2,3,4,5]
    y = [5,4,3,2,1]
    fig = plt.figure()
    plt.plot(x, label='x')
    plt.plot(y, label='y')
    plt.legend(
        loc=6,              # 放置位置，預設 best 表示會自動出現在最適合的位置 (最不會遮住數據線條)
                            # 共有位置字串十種或數字 0~10 可選，表不同位置
        fontsize=20,        # 字體大小  
        shadow=True,        # 是否有陰影，預設 False 無陰影
        facecolor='#ccc',   # 底色
        edgecolor='#000',   # 邊框顏色
        title='test',       # 圖例標題
        title_fontsize=20)  # 圖例標題字體大小
    plt.show()

#----------------------設定座標軸位置----------------------

def gca_mpl():
    x = [1,2,3,4,5]
    fig = plt.figure()
    plt.subplot(221)
    plt.plot(x)
    # subplot() 建立的子圖表，使用 gca() 獲取目前圖表上的座標軸
    ax = plt.gca()
    return ax

def subplots_get_axes_mpl():
    x = [1,2,3,4,5]
    fig, ax = plt.subplots(2,2)
    # subplots() 建立的子圖表，可直接呼叫設定座標軸
    return ax[0][0]

def spines_mpl():
    x = [0,1,2,3,4,5]
    fig, ax = plt.subplots()
    ax.plot(x)
    ax.set_xlim(-6,6)
    ax.set_ylim(-6,6)
    """
    spines['top'] 表示上方座標軸
    spines['bottom'] 表示下方座標軸
    spines['left'] 表示左側座標軸
    spines['right'] 表示右側座標軸

    set_color: 設定座標軸顏色
    set_position: 設定座標軸位置，使用 ('axes', float) 或 ('data', float) 方式呈現，
                  float 數值表示座標軸的位置
    set_visible: 是否顯示座標軸，預設 True 顯示座標軸
    """ 
    ax.spines['right'].set_visible(False)           # 隱藏右邊與上邊邊框
    ax.spines['top'].set_visible(False)
    ax.spines['bottom'].set_position(('data',4))   # 把底部軸線往上移到 y=15 的資料位置
    ax.spines['left'].set_position(('axes',0.8))    # 把左邊軸線往右移一點 (在圖的 50% 位置)
    ax.spines['left'].set_color('pink')             # 改變左邊邊框的顏色
    plt.show()

    """
    換成 subplot() 執行後結果也會相同
    x = [0,1,2,3,4,5]
    fig = plt.figure()
    plt.subplot()
    plt.plot(x)
    plt.xlim(-6,6)
    plt.ylim(-6,6)
    ax = plt.gca()
    ax.spines['right'].set_visible(False)         
    ax.spines['top'].set_visible(False)
    ax.spines['bottom'].set_position(('data',4))  
    ax.spines['left'].set_position(('axes',0.8))    
    ax.spines['left'].set_color('pink')             
    plt.show()
    """

#-------設定座標軸設定座標軸刻度文字-------

def xticks_mpl():
    fig = plt.figure(figsize=(4,4))
    x = range(1,6)
    y = [1,2,3,4,5]
    labels = ['x_'+str(i) for i in x]
    plt.subplot()
    plt.xticks(ticks=x,         # 標籤內容，使用串列資料
               labels=labels,   # 標籤顯示文字，使用串列資料
               color='#f00',    # 文字顏色
               fontsize=20,     # 文字大小
               rotation=30)     # 設定大小 20，紅色、旋轉 30 度的標籤文字
    plt.plot(x,y)
    plt.show()

def set_xticklabels_mpl():
    fig = plt.figure(figsize=(4,4))
    x = range(5)
    y = [1,2,3,4,5]
    labels = ['x'+str(i) for i in x]
    ax = plt.subplot()
    ax.set_xticks(x)         # 設定刻度位置        
    # 使用 ax.set_xticklabels() 建立的圖表需要搭配 ax.set_xticks() or plt.xticks()
    # 如果單獨使用，會出現標籤位置錯誤的狀況
    ax.set_xticklabels(
            labels=labels,
            color='#00f',
            fontsize=20,
            rotation=10)     # 設定刻度文字與樣式
    plt.plot(x,y)
    plt.show()

def setp_mpl():
    # 透過 ax.get_xticklabels() 取得座標軸標籤物件後，就能進行對應的屬性設定
    fig = plt.figure(figsize=(4,4))
    x = range(5)
    y = [1,2,3,4,5]
    labels = ['x'+str(i) for i in x]
    ax = plt.subplot()
    ax.set_xticklabels(labels)  # 設定標籤內容
    ax.set_xticks(x)            # 設定刻度位置 
    plt.setp(ax.get_xticklabels(),  # 設定 x 軸          
             color='#00f',
             fontsize=20,
             rotation=-30)    
    plt.setp(ax.get_yticklabels(),  # 設定 y 軸
             color='#f00',
             fontsize=20,
             rotation=-30)    
    plt.plot(x,y)
    plt.show()

def tick_params_mpl():
    x = [1,2,3,4,5]
    fig = plt.figure()
    plt.plot(x)
    # 設定刻度的顯示樣式
    plt.tick_params(
        axis='x',           # 針對哪個軸做設定，預設 both，可以設定 x 或 y
        color='red',        # 刻度顏色
        width=5,            # 刻度寬度
        length=10,          # 刻度長度
        direction='inout',  # 刻度位置，預設 out，可以設定 in 或 inout
        colors='pink')      # 刻度和刻度文字的顏色，刻度顏色以 color 為主
    plt.show()

#------------資料文字標記------------

def text_mpl():
    x = [1,2,3,4,5]
    plt.plot(x)
    """
    參數:
    x: 圖表中的 x 座標
    y: 圖表中的 y 座標
    s: 要標註的文字
    fontdict: 可設定 fontsize 大小、fontweight 粗細、color 顏色等
    """
    plt.text(2.5,3,'a1',{'fontsize':18})    # 參數: x(), y() 
    plt.text(1,3.5,'a2',{'fontsize':18})    # s(), ()      
    plt.show()

def annotate_mpl():
    x = [1,2,3,4,5]
    plt.plot(x)
    plt.annotate(text='test',           # 要標註的文字
                 xy=(2.1,3),            # 要標註的資料點 xy 座標
                 xytext=(3,3.2),        # 要標註的文字 xy 座標
                 # xycoords: 座標系統，預設使用 data 表示資料點的位置
                 # textcoords: 文字坐標系統，對照 xycoords 使用
                 arrowprops={           # 箭頭參數
                    'width':1,          # 線條寬度
                    'headlength':8,     # 箭頭長度
                    'headwidth':10,     # 箭頭寬度
                    'facecolor':'#000', # 箭頭顏色
                    'shrink':0.05},     # 線條和文字間距
                 fontsize=20)           # 文字大小
    plt.show()

def arrowstyle_mpl():
    x = [1,2,3,4,5]
    plt.plot(x)
    # 調整 arrowprops 參數裡 arrowstyle 屬性，可以設定不同箭頭樣式
    plt.annotate('test',
                xy=(2,3),
                xytext=(3,2),
                arrowprops={
                    'arrowstyle':'fancy, head_width=1, tail_width=1'},
                fontsize=20)
    plt.show()

def connectionstyle_mpl():
    x = [1,2,3,4,5]
    plt.plot(x)
    # 調整 arrowprops 參數裡 connectionstyle 屬性，可以設定不同連接彎曲樣式
    plt.annotate('t1',
                xy=(2,3),
                xytext=(3,1.5),
                arrowprops={
                    'arrowstyle':'fancy, head_width=1, tail_width=1',
                    'connectionstyle':'arc3, rad=-0.5'},
                fontsize=20)
    plt.annotate('t2',
                xy=(2,3),
                xytext=(1,4),
                arrowprops={
                    'arrowstyle':'->',
                    'connectionstyle':'arc3, rad=-0.5'},
                fontsize=20)
    plt.show()

def bbox_mpl():
    x = [1,2,3,4,5]
    plt.plot(x)
    # 圖表中標註的文字，可以使用 bbox 的參數設定標註文字的外框樣式
    plt.text(2.5,3,'test1',fontsize=20,bbox={
        'boxstyle':'round',
        'facecolor':'#ff0',
        'edgecolor':'#f00',
        'pad':0.5,
        'linewidth':5})
    plt.text(1,4,'test2',fontsize=20,rotation=-30,bbox={
        'boxstyle':'RArrow',
        'facecolor':'#0ff',
        'edgecolor':'#00c',
        'pad':0.5,
        'linewidth':5})
    plt.show()

def colorbar_mpl():
    # 在繪製圖表的後方，加上 colorbar()就可以在圖表上加入 colorbar
    x = [1,2,3,4,5,6,7,8,9,10]
    y = [11,8,26,16,9,17,23,4,14,10]
    plt.scatter(x, y, c=y, cmap='PiYG')  # 繪製散布圖，顏色使用 PiYG 的 colormap
    plt.colorbar()   # 加入 colorbar
    plt.show()

def polar_mpl():
    # 繪製極坐標圖表
    x = range(5)
    y = [7,8,5,12,6]
    fig = plt.figure()
    plt.subplot(projection='polar')  # 設定 projection='polar'
    # plt.subplot(polar=True)  # 設定 polar=True 也可以
    plt.bar(x,y)
    plt.show()

def threeD_mpl():
    # 繪製 3D 圖表
    fig = plt.figure(figsize=(6,6))
    ax = plt.subplot(projection='3d')   # 設定為 3D 圖表
    x = range(5)
    y = [1,5,8,4,6]
    ax.plot(x,y)
    plt.show()

def font_chinese_mpl():
    # 設定中文字型
    font1 = font(fname="LINESeedTW_OTF_Bd.otf")

    x = [1,2,3,4,5]
    fig = plt.figure()
    plt.plot(x)
    # 設定 fontproperties 參數，指定字型
    plt.title('這是圖表', fontproperties=font1, fontsize=20)
    plt.show()

def saveimg_mpl():
    # 將圖表保存為圖片檔案
    x = [1,2,3,4,5]
    fig = plt.figure()
    plt.plot(x)
    plt.title('test', fontsize=20)      # 標題為'test'，字體大小20
    plt.xlabel('X', fontsize=20)        # X軸標籤為'X'，字體大小20
    plt.ylabel('Y', fontsize=20)        # Y軸標籤為'Y'，字體大小20
    plt.savefig('test.png',             # 儲存圖表為PNG圖片
                transparent=True,       # 背景透明
                bbox_inches='tight',    # 圖像邊界緊縮
                pad_inches=1)           # 邊界與文字之間增加1吋間距
    plt.show()

def animation_mpl():
    # 使用 FuncAnimation 製作動畫
    fig, ax = plt.subplots()  # 建立單一圖表
    ax.set_xlim(0,10)         # 設定 x 軸範圍 0～10
    ax.set_ylim(0,10)         # 設定 y 軸範圍 0～10

    def init():
        ax.scatter(2, 8)      # 一開始要執行的韓式，在 (2,8) 的位置畫點

    def run(data):
        if data>0:
            ax.scatter(data, data)    # 如果資料大於 0，就在圖表上畫點
        else:
            pass

    ani = animation.FuncAnimation(fig, run, frames=10, interval=10, init_func=init)  # 製作動畫
    ani.save('animation.gif', fps=10)   # 儲存為 gif
    plt.show()

def plot_mpl():
    # 繪製折線圖
    x = [1,2,3,4,5]
    # 畫出顏色紅色、圓形錨點、虛線、粗細 2、資料點大小 6 的線條
    plt.plot(x,color='r', marker='o', linestyle='--', linewidth=2, markersize=6)
    plt.show()

def scatter_mpl():
    # 繪製散布圖
    x = [1,2,3,4,5,6,7,8,9,10]
    y = [11,8,26,16,9,17,23,4,14,10]

    plt.scatter(x,y)
    plt.show()

def bar_mpl():
    # 繪製長條圖
    x = [1,2,3,4,5]        # 水平資料點
    h = [10,20,30,40,50]   # 高度
    plt.bar(x,h)
    plt.show()

def pie_mpl():
    # 繪製圓餅圖
    x = [1,2,3,4,5]
    plt.pie(
        x,              # 資料來源，每個值代表一個圓餅分區比例
        radius=1.5,     # 設定圓餅圖半徑大小為1.5
        labels=x        # 各分區標籤同資料內容
    ) 
    plt.show()

def donut_mpl():
    # 繪製甜甜圈圖
    x = [1,2,3,4,5]
    plt.pie(x,
            labels=x,
            radius=1.5,
            wedgeprops={'linewidth':3,'edgecolor':'w','width':0.5}) # 分區邊框線寬設為3 分區邊框顏色設為白色 甜甜圈內圈寬度0.5
    plt.show()

def contour_mpl():
    # 繪製等高線圖
    x = range(5)
    y = range(5)
    z = [[0,0,0,0,0],           # 為xy各座標點的高度值二維列表
        [0,1,0,0,0],
        [0,0,2,0,0],
        [0,0,0,0,0],
        [0,0,0,3,0]]
    plt.contour(x,y,z,levels=5) # 等高線級數為5級
    plt.show()

def step_mpl():
    # 繪製階梯圖
    x = [1,2,3,4,5]
    y = list(range(10,100,20))   # 產生 10～100 間隔 20 的數字
    plt.step(x,y)
    plt.show()

def stackline_mpl():
    # 繪製堆疊折線圖
    x = range(0,10)
    y = [1,5,10,6,9,20,18,19,22,12]
    plt.stackplot(x,y)
    plt.show()

def stackbar_mpl():
    # 繪製堆疊長條圖
    x = range(0,5)
    y1 = [2,8,3,12,6]           # 第一組數值
    y2 = [12,3,7,11,4]          # 第二組數值
    plt.bar(x, y1)              # 將y1數值畫成長條於x位置
    plt.bar(x, y2, bottom=y1)   # y2長條堆疊在y1上，形成堆疊長條圖
    plt.show()

# def polarbar_mpl():
#     # 繪製極坐標長條圖
#     x = x = [math.radians(i*72) for i in range(5)]   # 由角度轉換成弧度
#     y = [7,8,5,12,6]
#     fig = plt.figure(figsize=(6,6))
#     plt.subplot(projection='polar')  # 設定 projection='polar' 表示極座標系統
#     # plt.subplot(polar=True)
#     plt.bar(x,y)
#     plt.show()

def polarscatter_mpl():
    # 繪製極坐標散布圖
    x = range(10)
    y = [7,8,5,12,6,10,19,13,5,9]
    fig = plt.figure(figsize=(6,6))        # 設定圖表大小為6x6
    plt.subplot(projection='polar')        # 設定為極座標
    plt.scatter(x,
                y,
                s=[i*100 for i in y],      # 點大小與半徑成比例放大
                alpha=0.5)                 # 點的透明度為0.5
    plt.show()

def bar3d_mpl():
    # 繪製 3D 長條圖
    fig = plt.figure(figsize=(6,6))               # 設定圖表大小為6x6英吋
    ax = plt.subplot(projection='3d')             # 設定子圖為3D模式

    x = [2,4,6,8,10]                              # 長條所在的x軸位置列表
    y = 10                                        # y軸固定在10的位置
    z = 1                                         # 長條底部的z軸起點

    ax.bar3d(
        x,                                        # 長條的x軸起點座標
        y,                                        # 長條的y軸起點座標
        z,                                        # 長條的z軸起點座標
        dx=1,                                     # 長條在x方向的寬度
        dy=1,                                     # 長條在y方向的寬度
        dz=[1,2,3,4,5]                            # 各長條的高度，對應x位置
    )
    plt.show()

def scatter3d_mpl():
    # 繪製 3D 散布圖
    fig = plt.figure(figsize=(10,8))
    ax = plt.subplot(projection='3d')
    x = [random.randint(0,100) for i in range(150)] # x座標隨機數據
    y = [random.randint(0,100) for i in range(150)] # y座標隨機數據
    z = [random.randint(0,100) for i in range(150)] # z座標隨機數據

    # 繪製三組3D散布點，使用不同座標組合與顏色映射
    ax.scatter(x,y,z,s=90,c=z,cmap='Reds')
    ax.scatter(y,z,x,s=90,c=x,cmap='Blues')
    ax.scatter(z,x,y,s=90,c=y,cmap='Greens')
    plt.show()

if __name__ == "__main__":

    # implict_figure = implicit_figure_mpl()
    # explicit_figure = explicit_figure_mpl()
    # subplot = subplot_mpl()
    # subplots = subplots_mpl()
    # add_subplot = add_subplot_mpl()
    # tight_layout = tight_layout_mpl()
    # adjust = adjust_mpl()
    # tool = tool_mpl()
    # subplot2grid = subplot2grid_mpl()
    # title = title_mpl()
    # set_title = set_title_mpl()
    # suptitle = suptitle_mpl()
    # xy_label = xy_label_mpl()
    # xy_lim = xy_lim_mpl()
    # xy_ticks = xy_ticks_mpl()
    # tick_params = tick_params_mpl()
    # grid = grid_mpl()
    # legend = legend_mpl()
    # gca = gca_mpl()
    # subplots_get_axes = subplots_get_axes_mpl()
    # spines = spines_mpl()
    # xticks = xticks_mpl()
    # set_xticklabels = set_xticklabels_mpl()
    # setp = setp_mpl()
    # tick_params = tick_params_mpl()
    # text = text_mpl()
    # annotate = annotate_mpl()
    # arrowstyle = arrowstyle_mpl()
    # connectionstyle = connectionstyle_mpl()
    # bbox = bbox_mpl()
    # colorbar = colorbar_mpl()
    # polar = polar_mpl()
    # threeD = threeD_mpl()
    # font_chinese = font_chinese_mpl()
    # saveimg = saveimg_mpl()
    animate = animation_mpl()
    # plot = plot_mpl()
    # scatter = scatter_mpl()
    # bar = bar_mpl()
    # pie = pie_mpl()
    # donut = donut_mpl()
    # contour = contour_mpl()
    # step = step_mpl()
    # stackline = stackline_mpl()
    # stackbar = stackbar_mpl()
    # polarscatter = polarscatter_mpl()
    # bar3d = bar3d_mpl()
    # scatter3d = scatter3d_mpl()


    # print(gca)
    # print(subplots_get_axes)
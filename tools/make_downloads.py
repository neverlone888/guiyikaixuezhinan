# -*- coding: utf-8 -*-
"""Generate downloadable PDF guides for 贵州医科大学入学指南."""
import os, re
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                ListFlowable, ListItem, HRFlowable, KeepTogether)

pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
FONT = 'STSong-Light'
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'downloads')
os.makedirs(OUT, exist_ok=True)

PRIMARY = HexColor('#0B5FA5')
PRIMARY_DARK = HexColor('#08447A')
ACCENT = HexColor('#0FA88B')
WARM = HexColor('#F59E0B')
GREY = HexColor('#5E6E7E')
LIGHT = HexColor('#E8F1FA')

def styles():
    title = ParagraphStyle('title', fontName=FONT, fontSize=20, leading=28, textColor=PRIMARY_DARK, spaceAfter=2)
    subtitle = ParagraphStyle('subtitle', fontName=FONT, fontSize=10.5, leading=16, textColor=GREY)
    h1 = ParagraphStyle('h1', fontName=FONT, fontSize=14, leading=20, textColor=PRIMARY, spaceBefore=14, spaceAfter=6)
    body = ParagraphStyle('body', fontName=FONT, fontSize=10.5, leading=17, textColor=HexColor('#22303E'))
    body_small = ParagraphStyle('body_small', parent=body, fontSize=9.5, leading=15, textColor=GREY)
    note = ParagraphStyle('note', fontName=FONT, fontSize=9.5, leading=15, textColor=WARM)
    return title, subtitle, h1, body, body_small, note

def header_footer(doc):
    def draw(canv, doc_):
        w, h = A4
        canv.saveState()
        canv.setFillColor(PRIMARY)
        canv.rect(0, h-14*mm, w, 14*mm, stroke=0, fill=1)
        canv.setFillColor(ACCENT)
        canv.rect(0, h-14*mm, 4*mm, 14*mm, stroke=0, fill=1)
        canv.setFillColor(HexColor('#FFFFFF'))
        canv.setFont(FONT, 11)
        canv.drawString(12*mm, h-9.5*mm, '贵州医科大学入学指南')
        canv.setFillColor(HexColor('#BFE3FF'))
        canv.setFont(FONT, 8.5)
        canv.drawRightString(w-12*mm, h-9.5*mm, 'GUZHOU MEDICAL UNIVERSITY · GUIDE FOR NEW STUDENTS')
        canv.setFillColor(GREY)
        canv.setFont(FONT, 8.5)
        canv.drawCentredString(w/2, 8*mm, '第 %d 页 · 本资料仅供新生参考，请以学校官方通知为准' % doc.page)
        canv.restoreState()
    return draw

def build_pdf(fname, title_text, sub_text, story):
    path = os.path.join(OUT, fname)
    title, subtitle, h1, body, body_small, note = styles()
    doc = SimpleDocTemplate(path, pagesize=A4,
                            topMargin=20*mm, bottomMargin=16*mm, leftMargin=16*mm, rightMargin=16*mm,
                            title=title_text)
    st = [Paragraph(title_text, title), Paragraph(sub_text, subtitle), Spacer(1, 6),
          HRFlowable(width='100%', thickness=1.2, color=ACCENT, spaceAfter=2)] + story
    doc.build(st, onFirstPage=header_footer(doc), onLaterPages=header_footer(doc))
    return path

def bullet(body, text):
    return ListItem(Paragraph(text, body), leftIndent=10)

def checks(body, items):
    out = []
    for it in items:
        out.append(Paragraph('☐  ' + it, body))
    return out

# ---------- 1. 入学材料清单 ----------
items1 = [
    ('一、必备证件（随身携带）', [
        '录取通知书（报到核验第一凭证，请随身携带）',
        '本人身份证及复印件（建议复印3—5份备用）',
        '近期免冠证件照：一寸、两寸各8—10张（蓝底/白底，另存电子版）',
        '党团组织关系材料（团员证/介绍信，线上同步在“智慧团建”转接）',
        '户口迁移证（自愿迁移的同学按当地公安要求办理）',
        '本人名下银行卡（用于缴纳学费与发放奖助学金）',
        '兵役登记证（年满18周岁男性新生，按当地武装部要求办理）',
        '高中纸质档案（需自带档案省份的同学，切勿拆封）',
        '录取通知书内附带材料（银行卡开户资料、家庭情况调查表等）',
    ]),
    ('二、报到前线上事项', [
        '登录学校新生服务系统，核对个人信息并修改初始密码',
        '通过官方缴费平台完成学费、住宿费缴纳，保留缴费凭证',
        '按提示完成信息采集、军训服尺码、床上用品预订、线上选宿',
        '加入学院官方新生群（以辅导员通知为准）',
    ]),
    ('三、特别提醒', [
        '证件复印件与原件分开存放，谨防丢失',
        '学校不会通过私人微信/QQ/电话收取任何费用，谨防诈骗',
        '具体清单以随录取通知书寄发的《新生入学须知》为准',
    ]),
]
story1 = []
for head, its in items1:
    story1.append(Paragraph(head, styles()[2]))
    story1.append(Spacer(1, 2))
    for it in its:
        story1.append(Paragraph('☐  ' + it, styles()[3]))
        story1.append(Spacer(1, 1.5))
build_pdf('2026级新生入学材料清单.pdf', '2026级新生入学材料清单', '贵州医科大学入学指南 · 入学准备模块', story1)

# ---------- 2. 报到流程图 ----------
flow = [
    ('第1步 · 网上预报到', '收到录取通知书后，登录新生服务系统，核对信息、完成线上缴费与信息采集，按提示完成选宿等操作。'),
    ('第2步 · 抵校报到', '按录取通知书规定时间抵达校区；学校在车站、机场设有迎新接待点，到校后前往学院迎新服务台报到。'),
    ('第3步 · 材料核验', '出示录取通知书、身份证等材料完成资格核验，领取校园卡、宿舍钥匙与入学材料。'),
    ('第4步 · 入住宿舍', '按分配入住宿舍，整理床位与行李，熟悉楼栋设施，办理水电网等服务。'),
    ('第5步 · 入学教育与军训', '参加开学典礼、入学教育与体检，随后按安排开展军训，正式开启大学生活。'),
]
story2 = []
for i, (head, desc) in enumerate(flow, 1):
    story2.append(Paragraph(head, styles()[2]))
    story2.append(Paragraph(desc, styles()[3]))
    story2.append(Spacer(1, 4))
story2.append(Spacer(1, 4))
story2.append(Paragraph('温馨提示：报到高峰日交通拥堵，建议错峰出行；大件行李提前3—5天快递到校。', styles()[5]))
build_pdf('新生报到流程图.pdf', '新生报到流程图', '贵州医科大学入学指南 · 报到全流程五步走', story2)

# ---------- 3. 军训必备物品清单 ----------
t3 = [
    ('一、防护与护理', ['高倍防晒霜（训练前30分钟涂抹，休息及时补涂）', '晒后修复/保湿乳（芦荟胶等）', '纸巾、湿巾', '防蚊用品']),
    ('二、衣物与鞋袜', ['透气减震鞋垫', '多双吸汗棉袜', '白色/深色打底衫', '针线包（应急）']),
    ('三、饮水与药品', ['大容量水壶（1L以上）', '藿香正气水等防暑药品', '创可贴、碘伏', '润喉糖/含片']),
    ('四、其他小物', ['防晒冰袖', '小风扇/清凉贴', '少量现金', '笔记本']),
]
story3 = []
for head, its in t3:
    story3.append(Paragraph(head, styles()[2]))
    story3.append(Spacer(1, 2))
    for it in its:
        story3.append(Paragraph('☐  ' + it, styles()[3]))
        story3.append(Spacer(1, 1.5))
story3.append(Spacer(1, 4))
story3.append(Paragraph('提示：身体有特殊情况的同学请提前向辅导员报备，按学校规定办理免训、缓训或跟训手续。', styles()[5]))
build_pdf('军训必备物品清单.pdf', '军训必备物品清单', '贵州医科大学入学指南 · 军训指南模块', story3)

# ---------- 4. 新生问答全收录 ----------
src = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'js', 'faq-data.js')
with open(src, 'r', encoding='utf-8') as f:
    js = f.read()
items = re.findall(r'\{cat:"([^"]+)",\s*q:"([^"]+)",\s*a:"([^"]+)"\}', js)
story4 = []
cat_cur = None
for cat, q, a in items:
    if cat != cat_cur:
        cat_cur = cat
        story4.append(Spacer(1, 2))
        story4.append(Paragraph('▍' + cat + '（%d条）' % sum(1 for c,_,_ in items if c == cat), styles()[2]))
    story4.append(Paragraph('问：' + q, styles()[3]))
    story4.append(Paragraph('答：' + a, styles()[1].__class__('a', fontName=FONT, fontSize=9.5, leading=15, textColor=GREY, leftIndent=10)))
    story4.append(Spacer(1, 3))
story4.append(Spacer(1, 4))
story4.append(Paragraph('共收录 %d 条问答，来自“新生问答”模块，可在网站内搜索与分类检索。' % len(items), styles()[5]))
build_pdf('新生常见问题全收录.pdf', '新生常见问题全收录（%d条）' % len(items), '贵州医科大学入学指南 · 新生问答模块', story4)

# ---------- 5. 宿舍入住指南 ----------
t5 = [
    ('一、入住必做', ['登记入住信息，领取钥匙/门卡并核对床位', '检查室内设施设备，发现问题及时报修', '熟悉安全通道、开水间、洗衣房等位置', '与室友互相认识，共同商定宿舍公约']),
    ('二、宿舍“红线”', ['不使用电热毯、电饭锅等大功率电器', '不饲养宠物', '不留宿外来人员，访客按规定登记', '不酗酒、不喧哗，营造安静环境']),
    ('三、设施与安全', ['公共洗衣房扫码/刷卡使用，错峰洗衣', '集中热水按时段供应，错峰使用', '出门随手锁门，贵重物品入柜上锁', '不私拉乱接电线，人走断电', '遇紧急情况联系楼栋管理员或保卫处']),
]
story5 = []
for head, its in t5:
    story5.append(Paragraph(head, styles()[2]))
    story5.append(Spacer(1, 2))
    for it in its:
        story5.append(Paragraph('☐  ' + it, styles()[3]))
        story5.append(Spacer(1, 1.5))
story5.append(Spacer(1, 4))
story5.append(Paragraph('提醒：报到季谨防冒充“宿管”“学长学姐”上门推销，一律拒绝，有困难找楼栋管理员或辅导员。', styles()[5]))
build_pdf('宿舍入住指南.pdf', '宿舍入住指南', '贵州医科大学入学指南 · 宿舍环境模块', story5)

# ---------- 6. 校园生活服务指南 ----------
t6 = [
    ('一、餐饮', ['云漫湖校区设有多个学生食堂，各地风味窗口齐全', '一餐约10—20元，支持校园卡与扫码支付', '设有清真等民族餐饮窗口；可打包、可点外卖']),
    ('二、快递与购物', ['校内设有快递驿站，各大主流快递可收发', '快递地址：贵州省贵安新区安康大道6号贵州医科大学云漫湖校区', '校内及周边有超市、便利店、打印店，生活便捷']),
    ('三、网络与通讯', ['校园网覆盖教学与生活区域，用学号认证登录', '宿舍宽带可咨询学长学姐后按需办理，看清合约条款', '谨防校园代理推销高价套餐']),
    ('四、医疗与健康', ['校医院提供常见病诊疗与医保服务', '入学后按通知办理大学生医保', '心理健康教育与咨询中心可预约免费咨询']),
    ('五、运动与休闲', ['体育场馆、健身房对学生开放', '社团招新“百团大战”、迎新晚会等大型活动丰富多彩']),
]
story6 = []
for head, its in t6:
    story6.append(Paragraph(head, styles()[2]))
    story6.append(Spacer(1, 2))
    for it in its:
        story6.append(Paragraph('•  ' + it, styles()[3]))
        story6.append(Spacer(1, 1.5))
build_pdf('校园生活服务指南.pdf', '校园生活服务指南', '贵州医科大学入学指南 · 校园生活速览', story6)

# ---------- 7. 培养方案查阅指引 ----------
t7 = [
    '一、什么是培养方案',
    '培养方案是学校为各专业制定的人才培养蓝图，规定了学制与学分、课程体系、实践环节、毕业要求等，是大学四年学习安排的“路线图”。',
    '二、培养方案包含哪些内容',
    '1. 学制与总学分要求；2. 公共基础课、专业基础课、专业课与选修课结构；3. 实验、实习、见习等实践教学环节；4. 毕业与学位授予条件；5. 各学期课程安排建议。',
    '三、如何查阅',
    '1. 开学后关注学院教务通知，学院一般会组织新生解读培养方案；2. 通过学校教务系统查询专业培养方案与选课计划；3. 向辅导员、学业导师或学长学姐咨询。',
    '四、注意事项',
    '培养方案以学校教务部门最新发布版本为准；选课前请仔细核对课程代码与学分要求，避免漏修、错修影响毕业。',
]
story7 = []
for line in t7:
    if line.startswith(('一、', '二、', '三、', '四、')):
        story7.append(Paragraph(line, styles()[2]))
    else:
        story7.append(Paragraph(line, styles()[3]))
    story7.append(Spacer(1, 2))
build_pdf('培养方案查阅指引.pdf', '培养方案查阅指引', '贵州医科大学入学指南 · 资料下载模块', story7)

# ---------- 8. 重要政策要点速览 ----------
t8 = [
    ('一、奖助学金', ['国家奖学金、国家励志奖学金、校级奖学金及社会捐赠奖助学金等', '家庭经济困难可申请国家助学金、生源地助学贷款、勤工助学', '绿色通道：家庭经济困难新生可“先入学、后缴费”', '评定主要依据学业成绩与综合素质测评，每学年开展']),
    ('二、转专业', ['符合学校转专业政策的学生可在大一结束后申请', '具体条件、名额与流程以学校当年文件为准', '申请前建议深入了解目标专业的课程与就业方向']),
    ('三、医疗保险', ['入学后按学校通知统一办理大学生医保', '校医院就诊、转诊按医保政策报销，保留好票据', '具体政策以当地医保部门规定为准']),
    ('四、户口迁移', ['遵循自愿原则，迁入后为学生集体户口', '毕业时按就业或升学去向迁出']),
    ('五、安全提示', ['谨防刷单返利、冒充客服、校园贷等诈骗', '不轻信、不转账、不点击不明链接', '紧急情况：报警110、火警119、急救120，校内求助联系保卫处']),
]
story8 = []
for head, its in t8:
    story8.append(Paragraph(head, styles()[2]))
    story8.append(Spacer(1, 2))
    for it in its:
        story8.append(Paragraph('•  ' + it, styles()[3]))
        story8.append(Spacer(1, 1.5))
story8.append(Spacer(1, 4))
story8.append(Paragraph('以上要点仅供参考，具体政策与办理流程以学校最新官方文件为准。', styles()[5]))
build_pdf('重要政策要点速览.pdf', '重要政策要点速览', '贵州医科大学入学指南 · 资料下载模块', story8)


# ---------- 9. 学校信息与联系方式 ----------
t9 = [
    ('一、学校基本信息', [
        '院校名称：贵州医科大学（GUZHOU MEDICAL UNIVERSITY）',
        '院校国标代码：4152010660',
        '建校时间：1938年（前身为国立贵阳医学院）',
        '办学性质：公办院校',
        '办学类型：普通高等教育',
        '办学层次：研究生教育、本科教育',
        '学习形式：普通全日制',
        '主管单位：贵州省教育厅',
        '校训：诚於己、忠于群、敬往思来',
    ]),
    ('二、校区地址', [
        '云漫湖校区（主校区）：贵州省贵安新区安康大道6号，邮编 561113',
        '北校区：贵州省贵阳市北京路9号，邮编 550004',
        '寄快递地址：贵州省贵安新区安康大道6号贵州医科大学云漫湖校区（+楼栋，收件人写本人姓名与电话）',
    ]),
    ('三、官方联系方式', [
        '学校官网：www.gmc.edu.cn',
        '招生信息网：zkb.gmc.edu.cn',
        '招生就业处通讯地址：贵州省贵阳市北京路9号（邮编 550004）',
        '联系电话：0851-86908448（含传真）、0851-86908128、0851-88518448（学校放假前使用）',
        '招生监督电话：0851-88545307',
        '电子邮箱：gmczkb@gmc.edu.cn',
        '官方微信公众号：搜索“贵州医科大学”并认准认证标识',
    ]),
]
story9 = []
for head, its in t9:
    story9.append(Paragraph(head, styles()[2]))
    story9.append(Spacer(1, 2))
    for it in its:
        story9.append(Paragraph('•  ' + it, styles()[3]))
        story9.append(Spacer(1, 1.5))
story9.append(Spacer(1, 4))
story9.append(Paragraph('以上信息整理自学校2026年普通本科招生章程及官网，如有调整以学校最新公布为准。', styles()[5]))
build_pdf('学校信息与联系方式速览.pdf', '学校信息与联系方式速览', '贵州医科大学入学指南 · 联系学校模块', story9)

print('Generated:', os.listdir(OUT))

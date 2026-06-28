// new_days.js
// Content: training modules and daily prompts for FBP practice

export const DAYS = [
  {
    id: 1, label: "N1", title: "Power BI Cơ bản", color: "#C8440A", bg: "#FDEEE7",
    focus: "Data model · Visualisation · AR Dashboard layout",
    theory: {
      sections: [
        {
          heading: "Power BI là gì và tại sao FBP cần?",
          body: "Power BI = công cụ BI của Microsoft, biến raw data thành interactive dashboard. FBP dùng Power BI để monitor KPI realtime, tạo báo cáo variance tự động, và present insight cho management. Không cần code — chủ yếu drag & drop."
        },
        {
          heading: "3 thành phần cốt lõi",
          body: "1. Power Query (Get & Transform): import và clean data từ Excel/SAP/SQL. 2. Data Model: tạo relationship giữa các bảng (VD: bảng Invoice kết nối bảng Customer qua Customer_ID). 3. Report/Visuals: chọn chart type, kéo field vào, format màu sắc."
        },
        {
          heading: "AR Dashboard — layout chuẩn FBP",
          body: "Trang 1 — Overview: Total AR Outstanding, DSO gauge, % overdue. Trang 2 — Aging: Bar chart nhóm 0-30/31-60/61-90/>90 ngày theo khách hàng. Trang 3 — Trend: Line chart DSO theo tháng vs target. Filter: chọn tháng, region, sales rep."
        },
        {
          heading: "Cách Tâm làm dashboard thực tế từ SAP",
          body: "Export AR aging report từ SAP (transaction FBL5N) → lưu CSV → import vào Power BI → tạo cột 'Aging Bucket' bằng DAX: AgingBucket = IF([DaysPastDue]<=30,'0-30', IF([DaysPastDue]<=60,'31-60','60+')). Xong kéo vào Stacked Bar Chart."
        }
      ]
    },
    questions: [
      "Power BI khác Excel ở điểm nào? Khi nào nên dùng Power BI thay vì PivotTable?",
      "Mô tả layout một AR Dashboard bạn sẽ build cho FBP manager xem hàng tuần.",
      "DAX là gì? Viết công thức tính DSO trong Power BI.",
      "Bạn sẽ giải thích Power BI dashboard này với Sales Director như thế nào?"
    ],
    quiz: [
      {
        type: "mcq",
        q: "Power Query trong Power BI dùng để làm gì?",
        opts: [
          "Tạo biểu đồ và visual",
          "Import, clean và transform data trước khi load vào model",
          "Viết công thức tính toán như Excel",
          "Share dashboard lên cloud"
        ],
        answer: 1,
        explain: "Power Query = bước ETL (Extract-Transform-Load). Clean data ở đây trước, model và visual mới chính xác."
      },
      {
        type: "mcq",
        q: "Trong AR Dashboard, 'DSO gauge' hiển thị điều gì hữu ích nhất?",
        opts: [
          "Tổng số hóa đơn đã phát hành",
          "Số ngày thu hồi nợ trung bình so với target",
          "Doanh thu tháng hiện tại",
          "Số khách hàng mới"
        ],
        answer: 1,
        explain: "DSO gauge cho thấy ngay hiệu quả thu nợ vs target — đây là KPI cốt lõi manager muốn thấy đầu tiên."
      },
      {
        type: "mcq",
        q: "Tại sao Power BI tốt hơn Excel cho FBP reporting?",
        opts: [
          "Power BI tính toán nhanh hơn Excel",
          "Power BI miễn phí còn Excel mất phí",
          "Dashboard tự refresh từ nguồn data, interactive, dễ share với nhiều người",
          "Power BI có nhiều công thức hơn Excel"
        ],
        answer: 2,
        explain: "Ưu thế chính: auto-refresh + interactive filter + share link — Excel phải gửi file thủ công mỗi lần update."
      },
      {
        type: "fill",
        q: "3 trang chuẩn của AR Dashboard: ___ Overview, ___ Aging, ___ Trend.",
        answer: ["overview", "aging", "trend"],
        placeholder: "Nhập: Overview / Aging / Trend",
        explain: "Layout 3 trang: KPI tổng quan → phân tích aging theo khách hàng → xu hướng DSO theo thời gian."
      }
    ]
  },

  // N2..N7 follow same structure (kept intact from original content)
  // For brevity in this file preview, include the rest by importing or pasting full objects.
  // Ensure the full file in your repo contains all objects N2 through N7 as in the original.
];

export default DAYS;

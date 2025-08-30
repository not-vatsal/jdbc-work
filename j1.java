import java.sql.*;



class j1 {
    public static void main(String[] args) {
        try {
            // 1. Load Driver
            Class.forName("com.mysql.cj.jdbc.Driver");

            // 2. Connect to Database
            Connection con = DriverManager.getConnection(
                "jdbc:mysql://localhost:3306/WORLD", "root", "1234");

            Statement stmt = con.createStatement();

            // 3. Create Table (only run once, later you can comment this part)
            String createTable = "CREATE TABLE IF NOT EXISTS Table1 (" +
                                 "Group_Id INT, " +
                                 "Element VARCHAR(10), " +
                                 "Quantity INT)";
            stmt.executeUpdate(createTable);

            // 4. Insert Sample Data (use batch to avoid duplicates)
            stmt.executeUpdate("DELETE FROM Table1"); // clear old rows
            stmt.executeUpdate("INSERT INTO Table1 VALUES (1,'A',1)");
            stmt.executeUpdate("INSERT INTO Table1 VALUES (1,'B',1)");
            stmt.executeUpdate("INSERT INTO Table1 VALUES (2,'A',0)");
            stmt.executeUpdate("INSERT INTO Table1 VALUES (2,'B',1)");
            stmt.executeUpdate("INSERT INTO Table1 VALUES (3,'A',0)");
            stmt.executeUpdate("INSERT INTO Table1 VALUES (3,'B',0)");
            stmt.executeUpdate("INSERT INTO Table1 VALUES (3,'C',0)");
            stmt.executeUpdate("INSERT INTO Table1 VALUES (3,'D',0)");
            stmt.executeUpdate("INSERT INTO Table1 VALUES (3,'B',1)");

            // 5. SQL Query - groups with non-zero sum of quantity
            String query =
                "SELECT Group_Id, Element, Quantity " +
                "FROM Table1 " +
                "WHERE Group_Id IN (" +
                "   SELECT Group_Id " +
                "   FROM Table1 " +
                "   GROUP BY Group_Id " +
                "   HAVING SUM(Quantity) > 0" +
                ")";

            ResultSet rs = stmt.executeQuery(query);

            // 6. Display Results
            System.out.println("Group_Id | Element | Quantity");
            while (rs.next()) {
                int gid = rs.getInt("Group_Id");
                String elem = rs.getString("Element");
                int qty = rs.getInt("Quantity");
                System.out.println(gid + " | " + elem + " | " + qty);
            }

            // 7. Close Connection
            con.close();

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
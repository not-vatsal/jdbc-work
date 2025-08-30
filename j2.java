import java.sql.*;

public class j2 {
    public static void main(String[] args) throws SQLException, ClassNotFoundException{

        Class.forName("com.mysql.cj.jdbc.Driver");
        

        Connection con =DriverManager.getConnection("jdbc:mysql://localhost:3306/WORLD","root","1234");
        Statement stmt=con.createStatement();
        
        String query="Create table if not exists khushiKuttiKiBachi(name varchar(20),age int, gender char(1))";
        stmt.executeUpdate(query);
        
        stmt.executeUpdate("insert into khushiKuttiKiBachi values('vatsal',20,'f')");


        //ResultSet rs= stmt.executeQuery(query);


        con.close();





    }
    }
    


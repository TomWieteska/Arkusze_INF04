using Konsola;
using System.Collections.ObjectModel;
using System.Text;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Data;
using System.Windows.Documents;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using System.Windows.Navigation;
using System.Windows.Shapes;

namespace Desktop
{
    /// <summary>
    /// Interaction logic for MainWindow.xaml
    /// </summary>
    public partial class MainWindow : Window
    {
        public int LiczbaRekordow { get; set; }
        public List<Uczen> ListaUczniow { get; set; }
        public MainWindow()
        {
            InitializeComponent();
            ListaUczniow = new List<Uczen>();
            ListaUczniow = new Klasa("uczniowie.txt").Uczniowie;
            DataGrid.ItemsSource = ListaUczniow;
            LiczbaRekordow = ListaUczniow.Count;
          
        }

        private void SearchTextBox_TextChanged(object sender, TextChangedEventArgs e)
        {
           
            List<Uczen> ListaUczniowFiltrowana = new List<Uczen>();
            ListaUczniowFiltrowana = ListaUczniow.Where(u => u.Nazwisko.ToLower()
                                                                        .StartsWith(SearchTextBox.Text.ToLower()))
                                                                        .ToList();
            DataGrid.ItemsSource = ListaUczniowFiltrowana;
            
            LiczbaRekordowLabel.Content = ListaUczniowFiltrowana.Count.ToString();
        }
    }
}
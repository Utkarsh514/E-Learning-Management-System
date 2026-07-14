# Make course titles clickable on index.html and courses.html
$mapping = @{
    'course-1.jpg' = 'html'
    'course-2.jpg' = 'css'
    'course-3.jpg' = 'javascript'
    'course-4.jpg' = 'python'
    'course-5.jpg' = 'sql'
    'course-6.jpg' = 'chatgpt'
    'course-7.jpg' = 'aws'
    'course-8.jpg' = 'azure'
    'course-9.jpg' = 'excel'
    'course-10.jpg' = 'statistics'
    'course-11.jpg' = 'java'
    'course-12.png' = 'c'
}

$courseNames = @{
    'html' = 'HTML Course for Beginners'
    'css' = 'Front End Development-CSS'
    'javascript' = 'Introduction to JavaScript'
    'python' = 'Python Programming'
    'sql' = 'SQL for Data Science'
    'chatgpt' = 'ChatGPT for Beginners'
    'aws' = 'AWS for Beginners'
    'azure' = 'Microsoft Azure Essentials'
    'excel' = 'Introduction to MS Excel'
    'statistics' = 'Statistics For Data Science'
    'java' = 'Java Programming'
    'c' = 'C for Beginners'
}

foreach ($file in @('courses.html','index.html')) {
    $path = "d:\Project Report\eduLearning\E-Learning-Website-HTML-CSS-main\$file"
    if (!(Test-Path $path)) { continue }
    $content = [System.IO.File]::ReadAllText($path)
    
    foreach ($name in $courseNames.Keys) {
        $id = $name
        $title = $courseNames[$name]
        # Make course title text link to course page (only the ones that aren't already linked)
        $old = "<h5 class=""mb-1"">$title"
        $new = "<h5 class=""mb-1""><a href=""course.html?id=$id"" class=""text-dark"">$title</a>"
        $content = $content.Replace($old, $new)
    }
    
    [System.IO.File]::WriteAllText($path, $content)
    Write-Output "$file titles updated"
}

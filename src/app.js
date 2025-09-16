
(function() {
    'use strict';
    var app = angular.module('issueTracker', ['angularUtils.directives.dirPagination']);

    app.controller('IssueController', ['$scope', '$http', function($scope, $http) {
        $scope.issues = [];
        $scope.search = {};
        $scope.sort_by = 'updatedAt';
        $scope.sort_order = 'desc';
        $scope.pagination = {
            currentPage: 1,
            pageSize: 10,
            totalItems: 0
        };
        $scope.currentIssue = {};
        $scope.isEditing = false;

        $scope.getIssues = function(pageNumber) {
            $scope.pagination.currentPage = pageNumber;
            var params = {
                page: $scope.pagination.currentPage,
                pageSize: $scope.pagination.pageSize,
                sort_by: $scope.sort_by,
                sort_order: $scope.sort_order
            };

            // Add search filters
            if ($scope.search.title) params.title = $scope.search.title;
            if ($scope.search.status) params.status = $scope.search.status;
            if ($scope.search.priority) params.priority = $scope.search.priority;
            if ($scope.search.assignee) params.assignee = $scope.search.assignee;

            $http.get('/issues', { params: params }).then(function(response) {
                $scope.issues = response.data.issues;
                $scope.pagination.totalItems = response.data.total;
            });
        };

        $scope.sort = function(field) {
            if ($scope.sort_by === field) {
                $scope.sort_order = $scope.sort_order === 'asc' ? 'desc' : 'asc';
            } else {
                $scope.sort_by = field;
                $scope.sort_order = 'asc';
            }
            $scope.getIssues(1); // Reset to first page
        };

        $scope.$watch('search', function() {
            $scope.getIssues(1); // Reset to first page
        }, true);

        $scope.showIssueDetail = function(issue) {
            $scope.currentIssue = angular.copy(issue);
            $('#issueModal').modal('show');
        };

        $scope.openCreateModal = function() {
            $scope.currentIssue = {
                title: '',
                status: 'open',
                priority: 'medium',
                assignee: ''
            };
            $scope.isEditing = false;
            $('#issueModal').modal('show');
        };

        $scope.saveIssue = function() {
            if ($scope.currentIssue.id) {
                $http.put('/issues/' + $scope.currentIssue.id, $scope.currentIssue).then(function() {
                    $('#issueModal').modal('hide');
                    $scope.getIssues($scope.pagination.currentPage);
                });
            } else {
                $http.post('/issues', $scope.currentIssue).then(function() {
                    $('#issueModal').modal('hide');
                    $scope.getIssues(1); // Go to first page to see the new issue
                });
            }
        };
        
        // Initial load
        $scope.getIssues(1);
    }]);
})();

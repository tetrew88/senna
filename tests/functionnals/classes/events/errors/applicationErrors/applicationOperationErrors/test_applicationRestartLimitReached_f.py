"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationRestartLimitReached import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationRestartLimitReached_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationRestartLimitReached

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                application given up
    """

    eventClass = ApplicationRestartLimitReached
    target = ApplicationTarget()

    def test_scenario_application_given_up(self):
        # the real programs are started by the tests of the ApplicationMonitor
        targetApplication = Application(applicationName="weather", readOnly=False)
        targetApplication._applicationState = APPLICATION_CRASHED

        err = ApplicationRestartLimitReached(restartCount=5, restartPeriod=600.0, readOnly=False)
        assert err.set_target_from_application(targetApplication) == True

        received = ApplicationRestartLimitReached.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.applicationAction == "restart"
        assert received.restartCount == 5
        assert received.restartPeriod == 600.0
        assert received.targetApplicationName == "weather"
        assert received.targetApplicationState == "crashed"

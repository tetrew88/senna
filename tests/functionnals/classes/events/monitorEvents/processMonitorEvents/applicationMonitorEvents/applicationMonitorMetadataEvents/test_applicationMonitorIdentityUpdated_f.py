"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorIdentityUpdated
    target = ApplicationMonitorTarget()

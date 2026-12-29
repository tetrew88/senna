"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorDescriptionUpdated
    target = ApplicationMonitorTarget()

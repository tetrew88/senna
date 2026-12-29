"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorExtraDataUpdated
    target = ApplicationMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorSourceNameUpdated
    target = ApplicationMonitorTarget()

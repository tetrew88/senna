"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorSourceNameUpdated
    target = PlaceMonitorTarget()
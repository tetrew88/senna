"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMetadataEvent
    target = ApplicationTarget()

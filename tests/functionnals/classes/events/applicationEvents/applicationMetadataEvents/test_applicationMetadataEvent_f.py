"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMetadataEvent
    target = ApplicationTarget()

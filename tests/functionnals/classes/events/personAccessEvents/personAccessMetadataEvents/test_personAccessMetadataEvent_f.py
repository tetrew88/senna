"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessMetadataEvent
    target = PersonAccessTarget()

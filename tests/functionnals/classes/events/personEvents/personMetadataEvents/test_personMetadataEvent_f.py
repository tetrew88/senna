"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonMetadataEvent
    target = PersonTarget()

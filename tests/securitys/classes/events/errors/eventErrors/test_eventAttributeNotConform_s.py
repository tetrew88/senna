"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventAttributeNotConform
    target = EventTarget()

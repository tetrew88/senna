"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventNotConform
    target = EventTarget()

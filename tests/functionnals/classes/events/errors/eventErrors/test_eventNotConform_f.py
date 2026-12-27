"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventNotConform
    target = EventTarget()

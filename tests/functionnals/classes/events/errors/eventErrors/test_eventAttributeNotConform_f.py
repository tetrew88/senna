"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventAttributeNotConform
    target = EventTarget()

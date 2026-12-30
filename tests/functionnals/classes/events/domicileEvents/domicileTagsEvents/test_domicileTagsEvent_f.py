"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileTagsEvent
    target = DomicileTarget()
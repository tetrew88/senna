"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileTagsEvent
    target = DomicileTarget()
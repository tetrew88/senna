"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileTagRemoved
    target = DomicileTarget()
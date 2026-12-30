"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileTagAdded
    target = DomicileTarget()
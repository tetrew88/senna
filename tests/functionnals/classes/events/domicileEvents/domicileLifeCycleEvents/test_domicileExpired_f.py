"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileExpired
    target = DomicileTarget()
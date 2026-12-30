"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileCloned
    target = DomicileTarget()
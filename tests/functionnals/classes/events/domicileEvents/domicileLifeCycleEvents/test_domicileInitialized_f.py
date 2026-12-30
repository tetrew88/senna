"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileInitialized
    target = DomicileTarget()
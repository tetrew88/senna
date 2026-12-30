"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileCreated
    target = DomicileTarget()
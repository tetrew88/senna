"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileUpdated
    target = DomicileTarget()
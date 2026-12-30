"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileTimeToLiveUpdated
    target = DomicileTarget()
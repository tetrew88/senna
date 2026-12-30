"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileTimeToLiveResetted
    target = DomicileTarget()
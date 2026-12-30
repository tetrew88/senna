"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileTimeToLiveUpdated
    target = DomicileTarget()
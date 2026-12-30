"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileTimeToLiveResetted
    target = DomicileTarget()
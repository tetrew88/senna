"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileUpdated
    target = DomicileTarget()
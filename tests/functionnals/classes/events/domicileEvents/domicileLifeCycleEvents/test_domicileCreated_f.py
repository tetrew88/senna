"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileCreated
    target = DomicileTarget()
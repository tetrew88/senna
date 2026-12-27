"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemRefreshed import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemRefreshed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemRefreshed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemRefreshed
    target = SystemTarget()

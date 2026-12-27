"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemRefreshed import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemRefreshed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemRefreshed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemRefreshed
    target = SystemTarget()

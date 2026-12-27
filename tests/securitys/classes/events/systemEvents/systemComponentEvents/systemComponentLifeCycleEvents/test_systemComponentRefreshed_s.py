"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentRefreshed import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentRefreshed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentRefreshed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentRefreshed
    target = SystemComponentTarget()

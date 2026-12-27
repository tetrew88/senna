"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentRefreshed import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentRefreshed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentRefreshed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentRefreshed
    target = SystemComponentTarget()

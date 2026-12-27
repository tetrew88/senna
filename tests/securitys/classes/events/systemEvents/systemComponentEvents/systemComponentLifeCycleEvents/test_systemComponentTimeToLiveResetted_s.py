"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentTimeToLiveResetted
    target = SystemComponentTarget()

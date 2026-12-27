"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentTimeToLiveResetted
    target = SystemComponentTarget()

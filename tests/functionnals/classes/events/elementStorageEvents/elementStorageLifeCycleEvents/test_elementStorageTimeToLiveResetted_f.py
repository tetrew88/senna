"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageTimeToLiveResetted
    target = ElementStorageTarget()
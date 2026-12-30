"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageTimeToLiveUpdated
    target = ElementStorageTarget()
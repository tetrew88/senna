"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemComponentAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentAdded
    target = SystemTarget()

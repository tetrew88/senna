"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemComponentAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentAdded
    target = SystemTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemComponentRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentRemoved
    target = SystemTarget()

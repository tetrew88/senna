"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemTagAdded
    target = OperatingSystemTarget()

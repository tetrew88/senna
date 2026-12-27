"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemTagRemoved
    target = OperatingSystemTarget()

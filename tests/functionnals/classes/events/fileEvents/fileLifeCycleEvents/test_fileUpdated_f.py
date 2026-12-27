"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileUpdated
    target = FileTarget()

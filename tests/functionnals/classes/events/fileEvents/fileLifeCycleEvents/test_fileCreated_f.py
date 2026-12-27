"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileCreated
    target = FileTarget()

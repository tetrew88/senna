"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileActivated
    target = FileTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileModificationDenied
    target = BytesConfigFileTarget()

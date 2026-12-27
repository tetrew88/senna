"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileSourceNameUpdated
    target = FileTarget()

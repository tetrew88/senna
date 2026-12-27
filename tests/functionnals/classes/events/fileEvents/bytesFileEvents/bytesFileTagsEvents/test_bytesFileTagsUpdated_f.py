"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileTagsUpdated
    target = BytesFileTarget()

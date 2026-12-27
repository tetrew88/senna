"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileSourceNameUpdated
    target = LogFileTarget()
